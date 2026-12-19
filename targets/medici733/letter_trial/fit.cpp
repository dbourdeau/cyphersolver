// Fit one Italian letter per observed sign family on one part of a manuscript.
// Usage: fit MODEL INPUT TRAIN_ROWS RESTARTS STEPS [--bridge]
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <random>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

const std::string alphabet = "abcdefghilmnopqrstuz";
const int letters = static_cast<int>(alphabet.size());

int main(int argc, char** argv) {
    const bool bridge = argc == 7 && std::string(argv[6]) == "--bridge";
    if (argc != 6 && !bridge) {
        std::cerr << "Usage: fit MODEL INPUT TRAIN_ROWS RESTARTS STEPS [--bridge]\n";
        return 1;
    }
    const int training_rows = std::stoi(argv[3]);
    const int restarts = std::stoi(argv[4]);
    const int steps = std::stoi(argv[5]);
    // A wildcard can occur in the conditioning history, never as a target.
    const int radix = letters + int(bridge);
    const int offsets[] = {0, letters, letters + radix * letters,
                           letters + radix * letters + radix * radix * letters};
    std::vector<float> model(offsets[3] + radix * radix * radix * letters);
    std::ifstream binary(argv[1], std::ios::binary);
    if (!binary.read(reinterpret_cast<char*>(model.data()), model.size() * sizeof(float)))
        throw std::runtime_error("Incomplete n-gram model");

    std::ifstream input(argv[2]);
    std::string line, name;
    std::getline(input, line);
    std::istringstream header(line);
    std::vector<std::string> names;
    while (header >> name) names.push_back(name);
    const int forms = static_cast<int>(names.size());
    std::vector<int> stream;
    std::vector<bool> training;
    int row = 0;
    while (std::getline(input, line)) {
        stream.insert(stream.end(), 3, -2); // No n-gram crosses a row break.
        training.insert(training.end(), 3, false);
        int id;
        std::istringstream cells(line);
        while (cells >> id) {
            if (id < -1 || id >= forms) throw std::runtime_error("Unknown sign index");
            stream.push_back(id);
            training.push_back(row < training_rows);
        }
        ++row;
    }
    const int length = static_cast<int>(stream.size());
    std::vector<int> order(length), frequency(forms);
    std::vector<std::vector<int>> affected(forms);
    int fitted = 0;
    for (int i = 0; i < length; ++i) {
        if (stream[i] < 0) continue;
        order[i] = 1;
        while (order[i] < 4 && stream[i - order[i]] >= (bridge ? -1 : 0)) ++order[i];
        if (training[i]) {
            ++frequency[stream[i]];
            ++fitted;
            for (int j = 0; j < order[i]; ++j)
                if (stream[i - j] >= 0) affected[stream[i - j]].push_back(i);
        }
    }
    if (!fitted || !forms) throw std::runtime_error("Empty training set");
    for (auto& positions : affected) {
        std::sort(positions.begin(), positions.end());
        positions.erase(std::unique(positions.begin(), positions.end()), positions.end());
    }
    std::vector<int> key(forms), best_key(forms), counts(letters);
    std::vector<double> previous(length), probabilities(letters);
    for (int i = 0; i < letters; ++i) probabilities[i] = std::exp(model[i]);
    auto window_score = [&](int i) {
        int index = 0;
        for (int j = i - order[i] + 1; j < i; ++j)
            index = index * radix + (stream[j] < 0 ? letters : key[stream[j]]);
        index = index * letters + key[stream[i]];
        return model[offsets[order[i] - 1] + index];
    };
    auto penalty = [&](int letter, int count) {
        return count ? count * std::log(count / (fitted * probabilities[letter])) : 0.;
    };
    std::mt19937 engine(733);
    std::uniform_real_distribution<double> unit(0, 1);
    std::discrete_distribution<int> sample_letter(probabilities.begin(), probabilities.end());
    double best_score = -1e100;
    for (int run = 0; run < restarts; ++run) {
        std::fill(counts.begin(), counts.end(), 0);
        for (int id = 0; id < forms; ++id) {
            key[id] = sample_letter(engine);
            counts[key[id]] += frequency[id];
        }
        double score = 0;
        for (int i = 0; i < length; ++i) {
            if (order[i] && training[i]) {
                previous[i] = window_score(i);
                score += previous[i];
            }
        }
        for (int j = 0; j < letters; ++j) score -= penalty(j, counts[j]);
        for (int step = 0; step < steps; ++step) {
            int id = engine() % forms;
            int old = key[id], next = sample_letter(engine), n = frequency[id];
            if (old == next || n == 0) continue;
            double delta = penalty(old, counts[old]) + penalty(next, counts[next])
                         - penalty(old, counts[old] - n) - penalty(next, counts[next] + n);
            key[id] = next;
            for (int i : affected[id]) delta += window_score(i) - previous[i];
            double temperature = 7 * std::exp(std::log(.09 / 7) * step / steps);
            if (delta < 0 && unit(engine) >= std::exp(delta / temperature)) {
                key[id] = old;
                continue;
            }
            score += delta;
            counts[old] -= n;
            counts[next] += n;
            for (int i : affected[id]) previous[i] = window_score(i);
            if (score > best_score) {
                best_score = score;
                best_key = key;
            }
        }
    }
    key = best_key;
    double heldout_score = 0;
    int windows = 0;
    for (int i = 0; i < length; ++i) {
        if (training[i] || !order[i]) continue;
        bool supported = true;
        for (int j = i - order[i] + 1; j <= i; ++j)
            if (stream[j] >= 0 && frequency[stream[j]] == 0) supported = false;
        if (supported) {
            heldout_score += window_score(i);
            ++windows;
        }
    }
    if (!windows) throw std::runtime_error("No held-out windows");
    std::cout << best_score / fitted << " " << heldout_score / windows << " " << windows << "\n";
    for (int id = 0; id < forms; ++id)
        std::cout << names[id] << " " << alphabet[key[id]] << " " << frequency[id] << "\n";
}

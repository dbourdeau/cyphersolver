# Shared loading and reading code for the Bern TrOCR Kurrent model. kurrent_exam, Claude Opus 5.5, 18 Dec 2026.
# Weights come only from model.safetensors (use_safetensors=True); no code from the model repository is run
# (no trust_remote_code); the folder holds no pickle weights.
import os, math, torch
from PIL import Image
from transformers import VisionEncoderDecoderModel, TrOCRProcessor

MODEL_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'sources', 'raw',
                                         'trocr_kurrent_2026-12-18'))

def device():
    return torch.device('mps') if torch.backends.mps.is_available() else torch.device('cpu')

def load(model_dir=MODEL_DIR, dev=None):
    dev = dev or device()
    proc = TrOCRProcessor.from_pretrained(model_dir)
    model = VisionEncoderDecoderModel.from_pretrained(model_dir, use_safetensors=True)
    model.config.decoder_start_token_id = proc.tokenizer.cls_token_id if model.config.decoder_start_token_id is None \
        else model.config.decoder_start_token_id
    model.config.pad_token_id = proc.tokenizer.pad_token_id
    model.config.eos_token_id = proc.tokenizer.sep_token_id
    model.to(dev).eval()
    return proc, model, dev

@torch.no_grad()
def read_lines(proc, model, dev, images, num_beams=8, n_return=8, max_new_tokens=96):
    """Beam search per line. Returns list of [(text, sequence_logprob), ...] best first."""
    out = []
    for im in images:
        pv = proc(images=im.convert('RGB'), return_tensors='pt').pixel_values.to(dev)
        g = model.generate(pv, num_beams=num_beams, num_return_sequences=n_return, max_new_tokens=max_new_tokens,
                           output_scores=True, return_dict_in_generate=True, early_stopping=True,
                           length_penalty=1.0)
        texts = proc.batch_decode(g.sequences, skip_special_tokens=True)
        scores = g.sequences_scores.float().cpu().tolist()
        out.append(list(zip(texts, scores)))
    return out

def mem_report():
    r = {}
    try:
        r['mps_alloc_GB'] = round(torch.mps.current_allocated_memory() / 1e9, 2)
        r['mps_driver_GB'] = round(torch.mps.driver_allocated_memory() / 1e9, 2)
    except Exception:
        pass
    import resource
    r['maxrss_GB'] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e9, 2)
    return r

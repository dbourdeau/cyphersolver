"""Pretty-print the JSON from throttle_bench.mjs (read from stdin) and judge it against the external targets."""
import sys, json
d = json.loads(sys.stdin.read())
for r in d:
    if 'error' in r: print('CPU x%s: %s' % (r['rate'], r['error'])); continue
    checks = [('first model frame <= 2500 ms (CWV LCP good)', r['first_model_frame_ms'], 2500, '<='),
              ('total blocking time <= 200 ms (Lighthouse good)', r['tbt_ms'], 200, '<='),
              ('sustained animation >= 30 fps', r['fps'], 30, '>=')]
    print('== CPU x%s, net %s, low=%s, %s | %s' % (r['rate'], r['net'], r['low'], r['viewport'], r['renderer'][:60]))
    print('   module load %s ms, longest task %s ms, worst frame %s ms, bytes needed %s' % (r['module_load_ms'], r['longest_task_ms'], r['worst_frame_ms'], [x['value'] for x in r['rows'] if x['name'].startswith('total bytes')][0]))
    print('   long tasks (ms): %s | page: fetch %s ms, build %s ms, first render %s ms after modules' % (r.get('long_tasks'), r.get('fetch_ms_page'), r.get('build_ms_page'), r.get('first_render_page')))
    for name, v, lim, op in checks:
        ok = v <= lim if op == '<=' else v >= lim
        print('   %-52s %8s   %s' % (name, v, 'PASS' if ok else 'FAIL'))

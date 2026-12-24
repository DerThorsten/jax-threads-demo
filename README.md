# jax with threads

A JupyterLite site whose Python kernel (xeus-python) is built with threads:
<https://derthorsten.github.io/jax-threads-demo/>

Experimental. The packages come from the emscripten-forge channel
`7x-experimental` (emscripten 7).

- `content/jax_threads.ipynb`: a jitted function in Python threads against
  one after the other, and a large matrix product, timed.
- `content/python_threads.ipynb`: four Python threads at the same time, and
  numpy in four threads against one after the other.
- `environment.yml`: the packages of the kernel. Every package exists with and
  without threads; the line `emscripten-abi=*=pthreads_*` selects the flavor
  with threads.
- `isolate.py`: threads need a cross-origin isolated page; GitHub Pages cannot
  send the headers for that, so a service worker
  ([coi-serviceworker](https://github.com/gzuidhof/coi-serviceworker)) adds them.
  JupyterLite's own service worker is switched off in `jupyter-lite.json`.

The kernel has 4 thread workers. jax (build 3 of jaxlib or newer) takes 3 of
them for itself (2 compute, 1 dispatch), so one Python thread can run next to
it.

Build and look at it locally:

    pixi run build
    pixi run serve

Run every notebook in a browser:

    pixi run -e test install-browser
    pixi run -e test check http://localhost:8000

Known limits: at most 4 threads at the same time. Tested in Chromium only.


# CS245


## License

(c) 2024 by [Yaniv Yacoby](https://yanivyacoby.github.io/) is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/?ref=chooser-v1).


## Installation

1. Install `micromamba` with `brew`. Initialize the shell with: `micromamba shell init -s zsh`.

2. Create the environment:
   ```
   mm create -n book -c conda-forge python=3.14 -y
   pip install -r requirements.txt
   ```
3. Activate environment: `mm activate book` or run `pip install -U "jax[cpu]" numpyro chex optax equinox diffrax scikit-learn pandas numpy matplotlib dill dominate pyyaml markdown Pillow jupyterlab "jupyter-book>=2" ipywidgets tqdm ipdb IProgress`

**Note:** Only install packages with `pip`. Micromamba seems to store the local paths on the machine.


## Building the Site

The site uses [Jupyter Book 2](https://jupyterbook.org), configured in `myst.yml`. It requires Node.js 22 or newer.

* `make build` generates `schedule.md` from `events.yml` and writes the site to `_build/html`.
* `make serve` starts a live preview. Restart it after changing `events.yml`.
* When adding a page or a homework link, add it to `toc` in `myst.yml`.


## Embedding Canva Figures

1. Make figure public for viewing
2. Get embed code and extract URL from it
3. Paste the following in markdown with the extracted URL:
```
<div class="canva-centered-embedding">
  <div class="canva-iframe-container">
    <iframe loading="lazy" class="canva-iframe"
      src="URL">
    </iframe>
  </div>
</div>
```
4. All figures are in [this directory](https://www.canva.com/folder/FAFIo00ejB4). 


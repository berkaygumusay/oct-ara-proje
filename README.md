# OCT Ara Proje — Choroid Segmentation and Thickness

This research project segments the choroid in optical coherence tomography (OCT) B-scans and estimates its thickness from the resulting binary mask. In the source annotations, the target is usually called `Posterior`. The masks mark a band beneath the retina consistent with the choroid.

## Workflow

1. Pair B-scans with reference masks, then resize the pairs to 256 × 256. The loader uses bilinear interpolation for scans and nearest-neighbor interpolation for masks.
2. Train a fully convolutional binary segmentation model using binary cross-entropy. Select the checkpoint using validation loss.
3. Threshold the predicted probabilities and evaluate foreground intersection over union (IoU) on held-out scans.
4. Measure the vertical distance between the upper and lower edges of the predicted mask in each image column. Plot the mask and the thickness profile, and report mean and maximum thickness over nonempty columns.

## Repository layout

| Path | Purpose |
| --- | --- |
| [`notebooks/01_train_and_evaluate.ipynb`](notebooks/01_train_and_evaluate.ipynb) | Configure the data, train the model and review held-out predictions. |
| [`notebooks/02_measure_thickness.ipynb`](notebooks/02_measure_thickness.ipynb) | Load a checkpoint and inspect the predicted thickness profile. |
| [`oct/data.py`](oct/data.py) | Match scan/mask files by stem, prepare arrays and calculate foreground IoU. |
| [`oct/models.py`](oct/models.py) | Define the compact, wide and batch-normalized U-Net variants. |
| [`oct/measure.py`](oct/measure.py) | Compute vertical boundary distances from a mask. |
| [`legacy/calculate_thickness.py`](legacy/calculate_thickness.py) | Keep the original interactive OpenCV prototype, including experimental contour fitting and perpendicular measurements. |

## Setup

Use Python 3.11 and run these commands from the repository root.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

## Local data and checkpoints

Supply scan/mask pairs in the layout below. Accepted formats include PNG, JPEG, BMP and TIFF. Each scan and its mask must have the same filename stem and original dimensions. Masks use black background and white foreground. The loader thresholds masks at 128 after resizing and reports missing pairs before loading.

```text
data/
├── train/        # training B-scans
├── train_masks/  # corresponding binary masks
├── val/          # validation B-scans
├── val_masks/
├── test/         # held-out B-scans
└── test_masks/
checkpoints/      # created by notebook 01 when training starts
```

The original collection contains 526 scans and 525 matching masks. The historic split is a starting point for locating files. Verify pairs and assign each patient to one split before starting a new evaluation. The local `data/` and `checkpoints/` directories, scan files, model files, annotation exports and generated reports are excluded from the repository.

## Running the notebooks

1. In **01_train_and_evaluate**, set `DATA`, `VARIANT` and the training parameters. The default `wide` variant matches the architecture of the historical checkpoint labeled SegFormer. It is a convolutional encoder-decoder with skip connections. The `compact` model uses fewer filters and rescales byte inputs internally. The `batchnorm` variant corresponds to the batch-normalized architecture explored in the original augmentation experiments.
2. Run the notebook to produce `checkpoints/<variant>.weights.h5` and view a scan beside its reference and predicted masks. The default BGR channel order matches the original OpenCV loader.
3. In **02_measure_thickness**, use the same model variant and preprocessing settings. Choose a test scan with `index` and run the profile cell. With compatible weights already available, you can start from notebook 02 and supply just the test split. For an archived full-model HDF5 checkpoint, point `load_weights` to its original local filename.

## Archived results and interpretation

A saved notebook run reported mean foreground IoU of **0.872** over the historical test split and **0.897** over training scans. File stems indicate that 26 acquisition groups contributed files to both historical splits. These are exploratory results from those splits. The organized notebooks enforce filename pairing and explicit validation, so reruns can produce different values.

The thickness profile uses the resized grid and reports pixels. Its distance is the difference between the top and bottom foreground row indices. A physical thickness estimate needs calibrated axial spacing for that grid. The column distance can span gaps in a fragmented mask and differs from thickness measured perpendicular to the layer. The interactive script in `legacy/` is retained as research reference code.

## Further reading

- [U-Net: Convolutional Networks for Biomedical Image Segmentation](https://arxiv.org/abs/1505.04597)
- [Validation of Macular Choroidal Thickness Measurements from Automated SD-OCT Image Segmentation](https://pubmed.ncbi.nlm.nih.gov/27668634/)

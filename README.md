# TCHONANG Shirt

A simple Python program that overlays a custom TCHONANG T-shirt onto photos using Pillow.

## Features

- Resize and crop photos to fit the T-shirt dimensions.
- Overlay the T-shirt onto the input photo.
- Save the final image.
- Validate command-line arguments and file extensions.

## Requirements

- Python 3
- Pillow

## Installation

Install the required library:

```bash
pip install pillow
```

## Usage

Run the program:

```bash
python shirt.py before.jpg after.jpg
```

- `before.jpg`: the original photo.
- `after.jpg`: the resulting image.

The program automatically resizes and crops the original photo before overlaying the T-shirt.

## Demo

### Photo 1

| Before | After |
| ------ | ----- |
| ![Before 1](images/before1.jpg) | ![After 1](images/after1.jpg) |

### Photo 2

| Before | After |
| ------ | ----- |
| ![Before 2](images/before2.jpg) | ![After 2](images/after2.jpg) |

### Photo 3

| Before | After |
| ------ | ----- |
| ![Before 3](images/before3.jpg) | ![After 3](images/after3.jpg) |

## Author

TCHONANG

## Acknowledgments

This project was completed as part of Harvard's CS50P – Introduction to Programming with Python, Problem Set 6.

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

<table>
  <tr>
    <th width="50%">Before</th>
    <th width="50%">After</th>
  </tr>
  <tr>
    <td><img src="images/before1.jpg" width="100%" /></td>
    <td><img src="images/after1.jpg" width="100%" /></td>
  </tr>
</table>

### Photo 2

<table>
  <tr>
    <th width="50%">Before</th>
    <th width="50%">After</th>
  </tr>
  <tr>
    <td><img src="images/before2.jpg" width="100%" /></td>
    <td><img src="images/after2.jpg" width="100%" /></td>
  </tr>
</table>

### Photo 3

<table>
  <tr>
    <th width="50%">Before</th>
    <th width="50%">After</th>
  </tr>
  <tr>
    <td><img src="images/before3.jpg" width="100%" /></td>
    <td><img src="images/after3.jpg" width="100%" /></td>
  </tr>
</table>

## Author

TCHONANG

## Acknowledgments
This project was completed as part of Harvard's CS50P – Introduction to Programming with Python, Problem Set 6.

This project was completed as part of Harvard's CS50P – Introduction to Programming with Python, Problem Set 6.

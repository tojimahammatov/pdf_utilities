import argparse
import pypdf as pdf

from typing import List
from pypdf.generic import RectangleObject


def crop_page(
    pdf_file: str,
    page_index: int,
    crop_bbox: List[float],
):
    # read pdf file
    pdf_reader = pdf.PdfReader(pdf_file)

    # create a writer for blank pdf
    pdf_writer = pdf.PdfWriter()

    # get necessary page by page_index
    page = pdf_reader.pages[page_index]
    width = page.mediabox.width
    height = page.mediabox.height

    # crop by updating cropbox property of the page
    # Rectangle Object for cropping edges => (left, bottom, right, top)
    top, left, bottom, right = crop_bbox
    page.cropbox = RectangleObject((width * left, height * bottom, width * top, height * right))

    for page in pdf_reader.pages:
        pdf_writer.add_page(page)

    output_file = pdf_file.replace('.pdf', '_cropped.pdf')
    with open(output_file, "wb") as fp:
        pdf_writer.write(fp)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('pdf_file', type=str, help='A pdf file to crop a page')
    parser.add_argument('page_index', type=int, help='An index for a page to crop its bounding boxes. Starts from 0')
    parser.add_argument('crop_bbox', type=str, help='A bounding box to define cropping area of page. Separated with comma. ' \
                                                        'Order is [Top_fraction, left_fraction, bottom_fraction, right_fraction].' \
                                                        'Example: 0.75,0.0,0.0,0.8' \
                                                        'This croppes 25% from top and 20% from right side of a page.')

    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    pdf_file: str = args.pdf_file
    page_index: int = args.page_index
    crop_bbox = args.crop_bbox
    crop_bbox = crop_bbox.split(',')
    crop_bbox = [float(p) for p in crop_bbox]

    # crop bbox is assumed to be [top_fraction, left_fraction, bottom_fraction, right_fraction] for cropping sizes; 
    # e.g: [0.75, 0.0, 0.0, 0.8] => crops 25% from top, 20% from right side of a page.
    crop_page(
        pdf_file=pdf_file,
        page_index=page_index,
        crop_bbox=crop_bbox,
    )

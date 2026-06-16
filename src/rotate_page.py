import argparse
import pypdf as pdf


def rotate_page(
    pdf_file: str,
    page_index: int,
    rotation_angle: int = 90,
):
    # read pdf file
    pdf_reader = pdf.PdfReader(pdf_file)

    # create a writer for blank pdf
    pdf_writer = pdf.PdfWriter()

    for page_num in range(len(pdf_reader.pages)):
        page = pdf_reader.pages[page_num]
        if page_num == page_index:
            page.rotate(rotation_angle)
        pdf_writer.add_page(page)

    output_file = pdf_file.replace('.pdf', '_rotated.pdf')
    with open(output_file, 'wb') as fp:
        pdf_writer.write(fp)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('pdf_file', type=str, help='A pdf file to rotate a page')
    parser.add_argument('page_index', type=int, help='A page index to rotate page. Starts from 0')
    parser.add_argument('rotation_angle', type=int, default=90, help='A rotation angle, must be divisible by 90. Default is 90')

    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    pdf_file: str = args.pdf_file
    page_index: int = args.page_index
    rotation_angle: int = args.rotation_angle

    rotate_page(
        pdf_file=pdf_file,
        page_index=page_index,
        rotation_angle=rotation_angle
    )

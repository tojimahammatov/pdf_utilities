import argparse
import pypdf as pdf


def extract_pages(
    pdf_file: str,
    start_page_index: int,
    end_page_index: int,
):
    # create reader for input pdf file
    pdf_reader = pdf.PdfReader(pdf_file)

    # create blank pdf for output
    pdf_writer = pdf.PdfWriter()

    # page count starts from 0 index
    start_page_index = 0 if start_page_index < 0 else start_page_index
    end_page_index = 0 if end_page_index < 0 else end_page_index

    if end_page_index > len(pdf_reader.pages):
        end_page_index = len(pdf_reader.pages)

    # Iterate over pages between start and end page indices
    # And add them into blank pdf file
    for i in range(start_page_index, end_page_index + 1, 1):
        pdf_writer.add_page(pdf_reader.pages[i])

    # save output pdf into file
    output_file = pdf_file.replace('.pdf', f'_{start_page_index + 1}-{end_page_index + 1}_pages.pdf')
    with open(output_file, 'wb') as fp:
        pdf_writer.write(fp)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('pdf_file', type=str, help='A pdf file to crop a page')
    parser.add_argument('start_page_index', type=int, help='A starting page index to extract pages. Inclusive and starts from 0')
    parser.add_argument('end_page_index', type=int, help='A ending page index to extract pages. Inclusive and starts from 0')

    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    pdf_file: str = args.pdf_file
    start_page_index: int = args.start_page_index
    end_page_index: int = args.end_page_index

    extract_pages(
        pdf_file=pdf_file,
        start_page_index=start_page_index,
        end_page_index=end_page_index,
    )

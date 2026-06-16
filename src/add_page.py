import argparse
import pypdf as pdf


def add_page(
    target_file: str,
    source_file: str,
    target_file_page_index: int,
    source_file_page_index: int,
    replace_page: bool = False,
):
    # read the PDF files
    target_file_reader = pdf.PdfReader(target_file)
    source_file_reader = pdf.PdfReader(source_file)

    # Create a new PdfFileWriter object which represents a blank PDF document
    pdf_writer = pdf.PdfWriter()

    # Loop through the pages of the first document
    for page_num in range(len(target_file_reader.pages)):
        if page_num == target_file_page_index:
            page = source_file_reader.pages[source_file_page_index]
            pdf_writer.add_page(page)
            if replace_page:
                continue

        page = target_file_reader.pages[page_num]
        pdf_writer.add_page(page)

    # exception case: if a page needs to be inserted to the end
    if target_file_page_index >= len(target_file_reader.pages):
        pdf_writer.add_page(source_file_reader.pages[source_file_page_index])

    # write output pdf into the a new file
    output_file = target_file.replace('.pdf', '_page_add.pdf')
    with open(output_file, 'wb') as fp:
        pdf_writer.write(fp)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('target_file', type=str, help='Target pdf file to insert a pdf page into')
    parser.add_argument('source_file', type=str, help='A pdf file to insert its one page into target file')
    parser.add_argument('target_file_page_index', type=int, help='An index for a new page in target file. Starts from 0')
    parser.add_argument('source_file_page_index', type=int, help='An index for a page of source file which should be inserted to target file. Starts from 0')
    parser.add_argument('--replace_page', action='store_true', default=False, help='A flag that enables if the page need to be replaced instead of insertion')

    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    target_file: str = args.target_file
    source_file: str = args.source_file
    target_file_page_index: int = args.target_file_page_index
    source_file_page_index: int = args.source_file_page_index
    replace_page: bool = args.replace_page

    add_page(
        target_file=target_file,
        source_file=source_file,
        target_file_page_index=target_file_page_index,
        source_file_page_index=source_file_page_index,
        replace_page=replace_page,
    )

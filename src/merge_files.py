import argparse
import pypdf as pdf


def merge_files(
    first_file: str,
    second_file: str,
):
    # create a new PdfWriter object which represents a blank PDF document
    pdf_writer = pdf.PdfWriter()

    # loop through files to be merged
    for file in [first_file, second_file]:
        pdf_writer.append(file)

    # save merged pdf into the a new pdf file
    output_file = first_file.replace('.pdf', '') + '_and_' + second_file.replace('.pdf', '')
    output_file = output_file + '_merged.pdf'
    with open(output_file, 'wb') as fp:
        pdf_writer.write(fp)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('first_file', type=str, help='The first pdf file to merge')
    parser.add_argument('second_file', type=str, help='The second pdf file to merge')

    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    first_file: str = args.first_file
    second_file: str = args.second_file

    merge_files(
        first_file=first_file,
        second_file=second_file,
    )

"""
Assignment: PDF to Markdown Conversion
Convert PDF documents to Markdown format using Docling with RapidOCR.

TODO: Complete the functions below to:
1. Load PDFs from the pdfs/ directory
2. Convert each PDF to Markdown using Docling
3. Save the converted Markdown files to data/markdown/
4. Handle errors gracefully and provide progress feedback
"""

import os
from pathlib import Path
from tqdm import tqdm
# TODO: Import necessary modules from docling
# from docling.document_converter import DocumentConverter
# from docling.datamodel.pipeline_options import PdfPipelineOptions


def convert_pdf_to_markdown(pdf_path, output_path):
    """
    Convert a single PDF file to Markdown format using Docling with RapidOCR.
    
    Args:
        pdf_path (str or Path): Path to the input PDF file
        output_path (str or Path): Path where the Markdown file should be saved
    
    Returns:
        bool: True if conversion successful, False otherwise
    
    TODO: Implement this function using Docling with RapidOCR
    Hints:
    - Configure Docling to use RapidOCR for better OCR quality:
        pipeline_options = PdfPipelineOptions()
        pipeline_options.do_ocr = True
        pipeline_options.ocr_engine = "rapidocr"
        converter = DocumentConverter(pipeline_options=pipeline_options)
    - Use converter.convert() to process the PDF
    - Extract markdown using result.document.export_to_markdown()
    - Handle potential errors (corrupted PDFs, permissions, etc.)
    - Save the converted markdown to output_path
    
    Example:
        # Configure OCR
        pipeline_options = PdfPipelineOptions()
        pipeline_options.do_ocr = True
        pipeline_options.ocr_engine = "rapidocr"
        
        # Create converter
        converter = DocumentConverter(pipeline_options=pipeline_options)
        
        # Convert PDF
        result = converter.convert(str(pdf_path))
        
        # Export to markdown
        markdown_content = result.document.export_to_markdown()
        
        # Save to file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
    """
    pass


def get_pdf_files(directory):
    """
    Get all PDF files from a directory.
    
    Args:
        directory (str or Path): Directory to search for PDFs
    
    Returns:
        list: List of Path objects for PDF files
    
    TODO: Implement this function
    Hints:
    - Use pathlib for path handling
    - Filter for .pdf extension (case-insensitive)
    - Return sorted list for consistency
    """
    pass


def main():
    """
    Main function to convert all PDFs in the pdfs/ directory.
    
    TODO: Implement the conversion pipeline
    Steps:
    1. Define input and output directories
    2. Create output directory if it doesn't exist
    3. Get list of PDF files
    4. Convert each PDF with progress tracking
    5. Report success/failure statistics
    """
    
    # Define directories
    pdf_dir = Path("/workspace/pdfs")
    markdown_dir = Path("/workspace/data/markdown")
    
    # TODO: Create output directory if it doesn't exist
    
    # TODO: Get list of PDF files
    
    # TODO: Convert each PDF
    # Hint: Use tqdm for progress bar
    
    # TODO: Print summary statistics
    print("\nConversion complete!")
    # print(f"Successfully converted: {success_count}/{total_count} files")


if __name__ == "__main__":
    main()

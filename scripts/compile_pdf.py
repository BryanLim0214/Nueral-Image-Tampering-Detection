from markdown_pdf import MarkdownPdf, Section

def build_pdf():
    pdf = MarkdownPdf(toc_level=0)
    with open('Final_Presentation_Report.md', 'r', encoding='utf-8') as f:
        content = f.read()
        
    # markdown-pdf does not support HTML tags well for images sometimes, 
    # but let's try. If it fails, we will replace HTML tags with standard Markdown image tags.
    content = content.replace('<img src="results/rf_cm.png" width="400" />', '![RF Confusion Matrix](results/rf_cm.png)')
    content = content.replace('<img src="results/cnn_cm.png" width="400" />', '![CNN Confusion Matrix](results/cnn_cm.png)')
    content = content.replace('<img src="results/cnn_history.png" width="600" />', '![Training History](results/cnn_history.png)')
    content = content.replace('<img src="results/cnn_roc.png" width="400" />', '![ROC Curve](results/cnn_roc.png)')

    pdf.add_section(Section(content))
    pdf.save('Project_3_Neural_Image_Tampering_Detection_Lim_Popoola.pdf')
    print("Successfully generated Project_3_Neural_Image_Tampering_Detection_Lim_Popoola.pdf")

if __name__ == "__main__":
    build_pdf()

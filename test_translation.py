import os
import fitz

def test_pdf_exists():
    assert os.path.exists("Hindi_Fitter.pdf"), "Hindi_Fitter.pdf does not exist"
    assert os.path.exists("Hindi_Electrical.pdf"), "Hindi_Electrical.pdf does not exist"
    assert os.path.getsize("Hindi_Fitter.pdf") > 1000, "Hindi_Fitter.pdf is suspiciously small"
    assert os.path.getsize("Hindi_Electrical.pdf") > 1000, "Hindi_Electrical.pdf is suspiciously small"
    print("Files exist and are non-empty.")

def test_pdf_contains_text():
    # Just checking first page to see if text extraction works
    doc = fitz.open("Hindi_Fitter.pdf")
    text = doc[0].get_text("text")
    assert len(text) > 50, "PDF contains very little text, might be empty or improperly generated"
    print("Files contain text.")

if __name__ == "__main__":
    test_pdf_exists()
    test_pdf_contains_text()
    print("All tests passed.")

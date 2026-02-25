from documents import *


if __name__ == "__main__":

    txt_app = TextEditor()
    doc1 = txt_app.new_file()
    doc1.content = "(if)"
    doc1.save_as("test_output.txt")


    img_app = GraphicEditor()
    doc2 = img_app.new_file()
    doc2.draw_something("Red Line")
    doc2.draw_something("Blue Circle")
    doc2.save_as("art_result.png")
    doc2.save_as("art_result.jpg")

    print("\nПроверьте рабочую директорию на наличие созданных файлов.")
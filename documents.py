from abc import ABC, abstractmethod
from PIL import Image, ImageDraw


class Document(ABC):
    def __init__(self):
        self.filename = None
        self.content = None

    @abstractmethod
    def open(self, path): pass

    @abstractmethod
    def save(self): pass

    @abstractmethod
    def save_as(self, path): pass

    @abstractmethod
    def print_doc(self): pass



class Application(ABC):
    def __init__(self):
        self.docs = []

    @abstractmethod
    def _create_document(self): pass

    def new_file(self):
        doc = self._create_document()
        self.docs.append(doc)
        return doc



class TextDocument(Document):
    def open(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            self.content = f.read()
            self.filename = path
        print(f"Текст загружен из {path}")

    def save(self):
        if self.filename:
            self.save_as(self.filename)

    def save_as(self, path):
        with open(path, 'w', encoding='utf-8') as f:
            f.write(str(self.content or ""))
        self.filename = path
        print(f"Текст сохранен в: {path}")

    def print_doc(self):
        print(f"ПЕЧАТЬ ТЕКСТА:\n{self.content}")


class TextEditor(Application):
    def _create_document(self):
        return TextDocument()



class GraphicDocument(Document):
    def __init__(self):
        super().__init__()

        self.image = Image.new('RGB', (400, 400), color='white')
        self.palette = ["Red Line", "Blue Circle"]

    def open(self, path):
        self.image = Image.open(path)
        self.filename = path
        print(f"Изображение {path} открыто.")

    def save(self):
        if self.filename:
            self.save_as(self.filename)

    def save_as(self, path):
        self.image.save(path)
        self.filename = path
        print(f"Изображение сохранено как: {path}")

    def draw_something(self, tool):
        draw = ImageDraw.Draw(self.image)
        if tool == "Red Line":
            draw.line((0, 0, 400, 400), fill="red", width=5)
        elif tool == "Blue Circle":
            draw.ellipse((100, 100, 300, 300), outline="blue", width=5)
        print(f"Применен инструмент: {tool}")

    def print_doc(self):
        self.image.show(title="Печать изображения")


class GraphicEditor(Application):
    def _create_document(self):
        return GraphicDocument()




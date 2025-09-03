class Book:
    def __init__(self, title: str, author: str, year: int):
        if title is None or not title.strip():
            raise ValueError("Judul tidak boleh kosong")
        if author is None or not author.strip():
            raise ValueError("Penulis tidak boleh kosong")
        if year < 0 or year > 2100:
            raise ValueError("Tahun tidak valid")

        self.title = title.strip()
        self.author = author.strip()
        self.year = year


    def _str_(self):
        return f"{self.title} by {self.author} ({self.year})"

    def _eq_(self, other):
        if not isinstance(other, Book):
            return False
        return (self.title == other.title and
                self.author == other.author and
                self.year == other.year)

    def _hash_(self):
        return hash((self.title, self.author, self.year))                


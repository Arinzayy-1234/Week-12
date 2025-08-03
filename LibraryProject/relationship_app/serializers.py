
from rest_framework import serializers

from . models import Book, Author, Librarian, Library

class AuthorSerializer(serializers.ModelSerializer):

    class Meta:
        
        model = Author
        fields = '__all__'

class BookSerializer(serializers.ModelSerializer):

    author_info = AuthorSerializer(source='author',  read_only=True)

    author = serializers.PrimaryKeyRelatedField(
    
        queryset=Author.objects.all()
        
    )
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'author_info']

    


class LibrarySerializer(serializers.ModelSerializer):

    book = BookSerializer(many=True, read_only=True)

    class Meta:
        model = Library

        fields = '__all__'

class LibrarianSerializer(serializers.ModelSerializer):

    library = LibrarySerializer(read_only=True)

    class Meta:

        model = Librarian

        fields = '__all__'
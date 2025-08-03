from django.shortcuts import render
from relationship_app.models import Book, Author,Librarian
from .models import Library
from django.views.generic.detail import DetailView
from rest_framework import viewsets
from . models import Author, Book, Librarian, Library
from . serializers import BookSerializer, AuthorSerializer, LibrarianSerializer, LibrarySerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.

def list_books(request):
    # retrieve all books
    all_books = Book.objects.all()
    context = {'books' : all_books}
    return render(request, 'relationship_app/list_books.html', context)

class LibraryDetailView(DetailView):

    model = Library
    template_name = 'relationship_app/library_detail.html'
    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)
        library = self.get_object()
        return context
        
class BookViewSet(viewsets.ModelViewSet):
    
    queryset = Book.objects.all()

    serializer_class = BookSerializer

class AuthorViewSet(viewsets.ModelViewSet):

    queryset = Author.objects.all()

    serializer_class = AuthorSerializer

class LibraryViewSet(viewsets.ModelViewSet):

    queryset = Library.objects.all()

    serializer_class = LibrarySerializer

class LibrarianViewSet(viewsets.ModelViewSet):

    queryset = Librarian.objects.all()

    serializer_class = LibrarianSerializer

class MyAPIView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):

        return Response('Welcome Authenticated Users')


from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . views import  BookViewSet, AuthorViewSet, LibraryViewSet, LibrarianViewSet

# Create a router instance

router = DefaultRouter()

# Register your ViewSets with the router

router.register('books', BookViewSet)
router.register('author', AuthorViewSet)
router.register('library',LibraryViewSet)
router.register('librarian', LibrarianViewSet)

    # The API URLs are now determined automatically by the router.
urlpatterns = [
    path('', include(router.urls)),
]
    

# library/views.py
from rest_framework import viewsets

from .models import Publisher, Author, Book, Review
from .serializers import (
    PublisherReadSerializer, PublisherWriteSerializer,
    AuthorReadSerializer, AuthorWriteSerializer, AuthorDetailSerializer,
    BookListListSerializer, BookListDetailSerializer, BookWriteSerializer,
    ReviewReadSerializer, ReviewWriteSerializer, ReviewDetailSerializer
)

class PublisherViewSet(viewsets.ModelViewSet):
    queryset = Publisher.objects.all()

    def get_serializer_class(self):
        if self.action in ('list', 'retrieve'):
            return PublisherReadSerializer
        return PublisherWriteSerializer


class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.select_related('publisher').prefetch_related('books')

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return AuthorDetailSerializer
        if self.action in ('list',):
            return AuthorReadSerializer
        return AuthorWriteSerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.select_related('author').prefetch_related('reviews').all()

    def get_serializer_class(self):
        if self.action == 'list':
            return BookListListSerializer
        if self.action == 'retrieve':
            return BookListDetailSerializer
        return BookWriteSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.select_related('book').all()

    def get_serializer_class(self):
        if self.action == "list":
            return ReviewReadSerializer
        if self.action == "retrieve":
            return ReviewDetailSerializer
        return ReviewWriteSerializer

from rest_framework import serializers
from .models import Publisher, Author, Book, Review

### PUBLISHER
class PublisherReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = ['id', 'name', 'country', 'website']

class PublisherWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = ['name', 'country', 'website']



### AUTHER
class AuthorReadSerializer(serializers.ModelSerializer):
    publisher = PublisherReadSerializer(read_only=True)

    class Meta:
        model = Author
        fields = ['id', 'name', 'email', 'bio', 'publisher']

class AuthorWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['name', 'email', 'bio', 'publisher']
    

### REVIEW
class ReviewReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'reviewer_name', 'rating', 'comment', 'created_at']

class ReviewWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['book', 'reviewer_name', 'rating', 'comment', 'created_at']





### BOOK
class BookListListSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.name', read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'pages', 'published_date', 'author']

### REVIEW DETAILS
class ReviewDetailSerializer(serializers.ModelSerializer):
    book = BookListListSerializer()
    class Meta:
        model = Review
        fields = ['book', 'reviewer_name', 'rating', 'comment', 'created_at']


class BookListDetailSerializer(serializers.ModelSerializer):
    author = AuthorReadSerializer()
    reviews = ReviewReadSerializer(many=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'pages', 'published_date', 'author', 'reviews']

class BookWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['title', 'pages', 'published_date', 'author']



class AuthorDetailSerializer(serializers.ModelSerializer):
    publisher = PublisherReadSerializer()
    books = BookListListSerializer(many=True)

    class Meta:
        model = Author
        fields = ['id', 'name', 'email', 'bio', 'publisher', 'books']


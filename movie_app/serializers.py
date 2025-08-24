from rest_framework import serializers
from .models import Movie

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'



class MovieSerializerrrses(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['title']
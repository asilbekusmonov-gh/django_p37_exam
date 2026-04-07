from django.contrib.auth.models import User
from django.db.models import Model, CharField, ForeignKey, CASCADE, ImageField, JSONField
from django.db.models.fields import TextField, BooleanField


class UserJson(Model):
    name = CharField(max_length=255)
    username = CharField(max_length=255)
    email = CharField(max_length=255)
    address = JSONField(max_length=255)
    phone = CharField(max_length=25)
    website = CharField(max_length=25)
    company = JSONField(max_length=255)


class Todos(Model):
    title = CharField(max_length=255)
    user = ForeignKey('apps.UserJson', CASCADE, related_name='todos')
    completed = BooleanField(default=False)


class Album(Model):
    title = CharField(max_length=25)
    user = ForeignKey('apps.UserJson', CASCADE, related_name='albums')


class Photo(Model):
    title = CharField(max_length=255)
    album = ForeignKey('apps.Album', CASCADE, related_name='photos')



class Post(Model):
    title = CharField(max_length=255)
    body = TextField()
    image = ImageField(upload_to='posts/%Y/%m/%d')
    user = ForeignKey('apps.UserJson', CASCADE, related_name='posts')


class Comment(Model):
    name = CharField(max_length=255)
    post = ForeignKey('apps.Post', CASCADE, related_name='comments')
    email = CharField(max_length=255)
    body = TextField()




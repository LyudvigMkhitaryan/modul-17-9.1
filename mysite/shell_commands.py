from django.contrib.auth.models import User
from NewsPortal.models import Author, Category, Post, Comment

# 1. Создать двух пользователей
user1 = User.objects.create_user('user1')
user2 = User.objects.create_user('user2')

# 2. Создать два объекта Author, связанных с пользователями
author1 = Author.objects.create(user=user1)
author2 = Author.objects.create(user=user2)

# 3. Добавить 4 категории
cat1 = Category.objects.create(name='Спорт')
cat2 = Category.objects.create(name='Политика')
cat3 = Category.objects.create(name='Образование')
cat4 = Category.objects.create(name='Технологии')

# 4. Создать 2 статьи и 1 новость
post1 = Post.objects.create(author=author1, post_type='AR', title='Статья 1', text='Текст статьи 1')
post2 = Post.objects.create(author=author1, post_type='AR', title='Статья 2', text='Текст статьи 2')
post3 = Post.objects.create(author=author2, post_type='NE', title='Новость 1', text='Текст новости 1')

# 5. Присвоить категории (в каждой статье/новости минимум 1 категория, в сумме не меньше 2)
post1.categories.add(cat1, cat2)
post2.categories.add(cat3)
post3.categories.add(cat2, cat4)

# 6. Создать 4 комментария (минимум 1 к каждому посту)
comment1 = Comment.objects.create(post=post1, user=user2, text='Комментарий 1 к статье 1')
comment2 = Comment.objects.create(post=post1, user=user1, text='Комментарий 2 к статье 1')
comment3 = Comment.objects.create(post=post2, user=user2, text='Комментарий к статье 2')
comment4 = Comment.objects.create(post=post3, user=user1, text='Комментарий к новости 1')

# 7. Применить like и dislike к постам и комментариям
post1.like()
post1.like()
post2.like()
post3.dislike()

comment1.like()
comment2.dislike()
comment3.like()
comment4.like()
comment4.like()

# 8. Обновить рейтинги авторов
author1.update_rating()
author2.update_rating()

# 9. Вывести username и рейтинг лучшего пользователя
best_author = Author.objects.order_by('-rating').first()
print(best_author.user.username, best_author.rating)

# 10. Вывести дату, username автора, рейтинг, заголовок и превью лучшей статьи (с сортировкой по рейтингу)
best_post = Post.objects.order_by('-rating').first()
print(best_post.created_at, best_post.author.user.username, best_post.rating, best_post.title, best_post.preview())

# 11. Вывести все комментарии к этой статье
comments = Comment.objects.filter(post=best_post)
for c in comments:
    print(c.created_at, c.user.username, c.rating, c.text)


1. pip install django
2. pip install djangorestframework
3. django-admin startproject mysite
4. cd mysite
5. python manage.py startapp movie_app
6. settings.py
7. models.py
9. python manage.py makemigrations and migrate
10. admin.py
11. python manage.py createsuperuser
12. serializers.py -> __all__
13. views.py -> viewsets
14. urls.py  -> router
15. filters: search, ordering, filters.py
16. pagination -> нагрузка/куч келбоо учун -> server(backend)
17. расширение -> serializers.py
18. list/detail -> serializers.py(related_name)
19. list/detail -> views.py(generics)
20. list/detail -> urls.py(path)
21. swagger -> авто документация(backend), (backend + frontend)
22. метод(функция) -> average_rating, count_rating
23. authorization -> jwt token, django-allauth
24. permission -> доступ алуу/беру ->
                views.py(all class: IsAuthenticatedOrReadOnly, CheckStatus, CheckOwnerReview)

25. pip freeze > requirements.txt
26. DRF Movie -> GitHub'ка жуктойбуз

















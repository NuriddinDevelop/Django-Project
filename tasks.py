from invoke import task

@task
def run(c):
    c.run('python manage.py runserver')

@task
def csp(c):
    c.run('python manage.py createsuperuser')

@task
def upd(c):
    c.run('python manage.py makemigrations')
    c.run('python manage.py migrate')
@task
def req(c):
    c.run("pip freeze > requirements.txt ")

@task
def ins(c, txt):
    c.run(f'pip install {txt}')


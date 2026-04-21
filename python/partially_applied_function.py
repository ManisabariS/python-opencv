from functools import partial


def create_gmail(username, domain="@gmail.com"):
    print(username+domain)

def create_ymail(username, domain="@ymail.com"):
    print(username+domain)
create_gmail ("mani")
create_ymail("sabari")

def create_mail (username, domain):
    print(username+domain)
gmail_partial = partial(create_mail, domain="@gmail.com")
ymail_partial=partial(create_mail, domain="@ymail.com")
gmail_partial("mani")
ymail_partial("sabari")




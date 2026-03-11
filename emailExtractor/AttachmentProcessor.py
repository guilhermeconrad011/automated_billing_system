from imap_tools import MailBox, AND

class AttachmentProcessor:
    def __init__(self):
        self.login = 'guilhermeconrado011@gmail.com'
        self.password = ''
        self.myMail = MailBox("imap.gmail.com").login(self.login, self.password)
    def executeExtractor(self):
        email_list = self.myMail.fetch(AND(from_='guilherme.lucas1111@gmail.com', subject="NF")) #from = quem mandou; subject = assunto
        # print(len(list(email_list)))
        for email in email_list:
            if len(email.attachments) > 0:

                print(email.subject)
                print(email.text) #corpo de email

if __name__ == '__main__':
    e = AttachmentProcessor()
    e.executeExtractor()
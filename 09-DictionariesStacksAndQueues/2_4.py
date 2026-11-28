# Zadanie 2.4. Wybieramy odebrane adresy występujące na liście spamu.

emails_received = {'john@example.com', 'spam1@example.com', 'spam2@example.com', 'jane@example.com'}  # Zapisuje adresy nadawców odebranych wiadomości.
spam_list = {'spam1@example.com', 'spam2@example.com'}  # Zapisuje adresy uznane w przykładzie za spam.
spam_emails = emails_received & spam_list  # Oblicza część wspólną obu zbiorów adresów.
print('Spam emails:', sorted(spam_emails))  # Wypisuje adresy sklasyfikowane jako spam w stałej kolejności.

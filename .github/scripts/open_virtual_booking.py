"""Point the Virtual Privates "Book with me" button at the booking page
and list the page in sitemap.xml and llms.txt. Safe to run more than once."""
import datetime, sys

if datetime.datetime.now(datetime.timezone.utc) < datetime.datetime(2027, 1, 1, 14, 0, tzinfo=datetime.timezone.utc):
    print("Too early: booking opens 2027-01-01 6:00am PST. Nothing changed.")
    sys.exit(0)

def edit(path, old, new):
    text = open(path, encoding="utf-8").read()
    if new in text:
        print(f"{path}: already updated"); return
    if old not in text:
        sys.exit(f"{path}: expected text not found")
    open(path, "w", encoding="utf-8").write(text.replace(old, new, 1))
    print(f"{path}: updated")

edit("services.html",
     '<a class="btn" href="mailto:taylor@livinglundin.com?subject=Virtual%20Private%20Inquiry">Book with me</a>',
     '<a class="btn" href="book-virtual.html">Book with me</a>')
edit("sitemap.xml",
     '  <url><loc>https://livinglundin.com/contact.html</loc>',
     '  <url><loc>https://livinglundin.com/book-virtual.html</loc><lastmod>2027-01-01</lastmod></url>\n  <url><loc>https://livinglundin.com/contact.html</loc>')
edit("llms.txt",
     '- [Contact](https://livinglundin.com/contact.html)',
     '- [Book a Virtual Private](https://livinglundin.com/book-virtual.html): Online scheduler to book a 1-hour Virtual Private ($90 per session).\n- [Contact](https://livinglundin.com/contact.html)')
edit("llms.txt",
     '- Instagram: https://instagram.com/livinglundin',
     '- Virtual Privates can be booked online: https://livinglundin.com/book-virtual.html\n- Instagram: https://instagram.com/livinglundin')

from django.test import SimpleTestCase
from django.urls import reverse


class BlogPagesTests(SimpleTestCase):
    def test_about_page(self):
        response = self.client.get(reverse("blog-about"))

        self.assertTemplateUsed(response, "blog/about.html")
        self.assertContains(response, "<h1>About Page!</h1>", html=True)

import unittest
from controle_acces_logiciels import conform, valid_url

class TestAcces(unittest.TestCase):
    def test_exact_et_onglet(self):
        for tool,url in [("vittascience","https://fr.vittascience.com/arduino/"),
                         ("draw.io","https://app.diagrams.net/"),
                         ("onshape","https://cad.onshape.com/signin")]:
            with self.subTest(tool=tool):
                self.assertTrue(conform(tool,f'<a href="{url}" target="_blank" rel="noopener">{url}</a>'))
                self.assertFalse(conform(tool,url))
                self.assertFalse(conform(tool,f'<a href="{url}">ouvrir</a>'))
                self.assertFalse(conform(tool,f'<a href="{url}" target="_blank">ouvrir</a>'))
    def test_rejette_accueil_et_hotes_trompeurs(self):
        self.assertFalse(valid_url("vittascience","https://fr.vittascience.com/"))
        self.assertFalse(valid_url("draw.io","https://app.diagrams.net.evil.example/"))
        self.assertFalse(valid_url("onshape","https://onshape.com/"))
        self.assertFalse(valid_url("onshape","http://cad.onshape.com/signin"))
        self.assertTrue(valid_url("onshape","https://ecole.onshape.com/signin"))
        self.assertFalse(valid_url("vittascience","https://other.example/arduino/"))
if __name__ == "__main__":
    unittest.main()

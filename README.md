# Projet d'Automatisation de Formulaire avec Selenium

Ce projet est un exemple d'automatisation du remplissage d'un formulaire web en utilisant Python et la bibliothèque Selenium.

## 🎯 Description

Le script principal navigue vers un formulaire Google Forms, dont l'URL est définie dans un fichier de configuration `.env`. Il est conçu pour remplir les champs du formulaire et le soumettre automatiquement. C'est une excellente base pour apprendre l'automatisation web.

## 🛠️ Prérequis

Avant de lancer le projet, assurez-vous d'avoir les éléments suivants installés sur votre machine :

*   Python 3.8+
*   `pip` (généralement inclus avec Python)
*   Un navigateur web (par exemple, Google Chrome, Firefox).
*   Le WebDriver correspondant à votre navigateur. Par exemple, ChromeDriver pour Chrome. Assurez-vous que le WebDriver est accessible via le `PATH` de votre système ou qu'il se trouve dans le même répertoire que votre script.

## 🚀 Installation

Suivez ces étapes pour mettre en place le projet :

1.  **Accédez au répertoire du projet :**
    ```bash
    cd "c:\Users\dhouh\Desktop\Tâches d'Automatisation\Training"
    ```

2.  **Créez un environnement virtuel** pour isoler les dépendances du projet :
    ```bash
    python -m venv venv
    ```

3.  **Activez l'environnement virtuel :**
    *   Sur Windows :
        ```cmd
        .\venv\Scripts\activate
        ```
    *   Sur macOS/Linux :
        ```bash
        source venv/bin/activate
        ```

4.  **Installez les bibliothèques nécessaires :**
    Il est recommandé de créer un fichier `requirements.txt` avec le contenu suivant :
    ```txt
    selenium
    python-dotenv
    ```
    Ensuite, installez-les en une seule commande :
    ```bash
    pip install -r requirements.txt
    ```

## ⚙️ Configuration

Le projet utilise un fichier `.env` pour stocker les variables de configuration, comme l'URL du formulaire. Votre fichier `c:\Users\dhouh\Desktop\Tâches d'Automatisation\Training\.env` est déjà configuré :

```properties
FORM_URL=https://docs.google.com/forms/d/e/1FAIpQLSfTa1aVD0TPtuTtaR4Tfw3HowJcRjvcxdLHfauX-43YcEq4gw/viewform?usp=header
```

## ▶️ Utilisation

Une fois l'installation et la configuration terminées, lancez le script d'automatisation avec la commande suivante (en supposant que votre script principal s'appelle `main.py`) :

```bash
python main.py
```
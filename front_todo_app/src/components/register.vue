<template>
  <div class="register-container">
    <h1>Inscription</h1>
    <form class="register-form">
      <div class="form-group">
        <label for="name">Nom</label>
        <input type="text" id="name" placeholder="Entrez votre nom" />
      </div>
      <div class="form-group">
        <label for="email">Email</label>
        <input type="email" id="email" placeholder="Entrez votre email" />
      </div>
      <div class="form-group">
        <label for="password">Mot de passe</label>
        <input type="password" id="password" placeholder="Créez un mot de passe" />
      </div>
      <div class="form-group">
        <label for="tel">Téléphone </label>
        <input type="tel" id="tel" placeholder="Numéro de téléphone" />
      </div>
      <button type="submit" class="btn-submit">S'inscrire</button>
      <p class="login-link">
        Déjà un compte ? <a href="#">Se connecter</a>
      </p>
    </form>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
.register-container {
  max-width: 400px;
  margin: 50px auto;
  padding: 20px;
  border: 1px solid #000;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  font-family: Arial, sans-serif;
  background-color: #fff;
  color: #000;
  margin-top: 250px;
}
h1 {
  text-align: center;
  color: #000;
}
.form-group {
  margin-bottom: 15px;
}
label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
  color: #000;
}
input {
  width: 100%;
  padding: 8px;
  border: 1px solid #000;
  border-radius: 4px;
  box-sizing: border-box;
  background-color: #fff;
  color: #000;
}
.btn-submit {
  width: 100%;
  padding: 10px;
  background-color: #000;
  color: #fff;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}
.btn-submit:hover {
  background-color: #333;
}
.login-link {
  text-align: center;
  margin-top: 15px;
  color: #000;
}
.login-link a {
  color: #000;
  text-decoration: none;
}
.login-link a:hover {
  text-decoration: underline;
}
</style>
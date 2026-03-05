<template>
  <div class="login-container">
    <h1>Connexion</h1>
    <form class="login-form">
      <div class="form-group">
        <label for="email">Email</label>
        <input type="email" id="email" placeholder="Entrez votre email" />
      </div>
      <div class="form-group">
        <label for="password">Mot de passe</label>
        <input type="password" id="password" placeholder="Entrez votre mot de passe" />
      </div>
      <button type="submit" class="btn-submit">Se connecter</button>
      <p class="register-link">
        Pas encore de compte ? <a href="#">S'inscrire</a>
      </p>
    </form>
  </div>
</template>

<script setup lang="ts">

</script>

<style scoped>

.login-container {
  max-width: 400px;
  margin: 50px auto;
  margin-top: 250px;
  padding: 20px;
  border: 1px solid #ccc;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  font-family: Arial, sans-serif;
}

h1 {
  text-align: center;
  color: #333;
}

.form-group {
  margin-bottom: 15px;
}

label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
}

input {
  width: 100%;
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 4px;
  box-sizing: border-box;
}

.btn-submit {
  width: 100%;
  padding: 10px;
  background-color: #070707;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}

.btn-submit:hover {
  background-color: #050505;
}

.register-link {
  text-align: center;
  margin-top: 15px;
}

.register-link a {
  color: #0c0c0c;
  text-decoration: none;
}

.register-link a:hover {
  text-decoration: underline;
}
</style>
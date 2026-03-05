<template>
  <div class="change-password-container">
    <form class="password-form">
      <h2>Changer le mot de passe</h2>
      <div class="form-group">
        <label for="old-password">Ancien mot de passe</label>
        <input type="password" id="old-password" placeholder="••••••••" />
      </div>
      <div class="form-group">
        <label for="new-password">Nouveau mot de passe</label>
        <input type="password" id="new-password" placeholder="••••••••" />
      </div>
      <div class="form-group">
        <label for="confirm-password">Confirmer le nouveau mot de passe</label>
        <input type="password" id="confirm-password" placeholder="••••••••" />
      </div>
      <button type="submit" class="btn-submit">Mettre à jour</button>
    </form>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
.change-password-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color: #f5f5f5;
}

.password-form {
  background-color: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
  width: 100%;
  max-width: 500px;
}

.password-form h2 {
  margin-top: 0;
  margin-bottom: 1.5rem;
  text-align: center;
  color: #333;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: bold;
  color: #555;
}

.form-group input {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ccc;
  border-radius: 4px;
  font-size: 1rem;
  box-sizing: border-box;
}

.btn-submit {
  width: 100%;
  padding: 0.75rem;
  background-color: #171718;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 1rem;
  cursor: pointer;
  transition: background-color 0.2s;
}

.btn-submit:hover {
  background-color: #0d0d0e;
}
</style>
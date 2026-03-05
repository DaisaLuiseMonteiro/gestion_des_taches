<template>
  <div class="edit-user-container">
    <form class="user-form">
      <h2>Modifier le profil</h2>
      <div class="form-group">
        <label for="name">Nom</label>
        <input type="text" id="name" placeholder="Votre nom" />
      </div>
      <div class="form-group">
        <label for="email">Email</label>
        <input type="email" id="email" placeholder="exemple@email.com" />
      </div>
      <div class="form-group">
        <label for="phone">Téléphone</label>
        <input type="tel" id="phone" placeholder="0123456789" />
      </div>
      <button type="submit" class="btn-submit">Mettre à jour</button>
    </form>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
.edit-user-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color: #f5f5f5;
}

.user-form {
  background-color: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
  width: 100%;
  max-width: 500px;
}

.user-form h2 {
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
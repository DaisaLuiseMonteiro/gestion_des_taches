<template>
  <div class="accueil-public">
    <header class="header">
      <h1>Plateforme de gestion des tâches</h1>
      <div class="login-icon">
        <button class="btn-login"> Se connecter</button>
        <router-link to="/login" title="Se connecter"></router-link>
      </div>
    </header>

    <main>
      <h2>Table des utilisateurs inscrits</h2>
      <table class="users-table">
        <thead>
          <tr>
            <th>Nom</th>
            <th>Email</th>
            <th>Téléphone</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Jean Dupont</td>
            <td>jean.dupont@example.com</td>
            <td>01 23 45 67 89</td>
          </tr>
          <tr>
            <td>Marie Curie</td>
            <td>marie.curie@example.com</td>
            <td>06 12 34 56 78</td>
          </tr>
        </tbody>
      </table>
    </main>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
.accueil-public {
  font-family: Arial, sans-serif;
  max-width: 1200px;
  margin: 0 auto;
  padding: 1rem;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 1rem;
  margin-bottom: 2rem;
}

.header h1 {
  margin: 0;
  font-size: 2rem;
}

.btn-login {
  padding: 0.5rem 1rem;
  background-color: #080808;
  color: white;
  border: none;
  border-radius: 15px;
  cursor: pointer;
  font-size: 1rem;
}

h2 {
  margin-bottom: 1rem;
}

.users-table {
  width: 100%;
  border-collapse: collapse;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.users-table th,
.users-table td {
  border: 1px solid #0e0d0d;
  padding: 0.75rem;
  text-align: left;
}

.users-table th {
  background-color: #f2f2f2;
  font-weight: bold;
}

.users-table tbody tr:nth-child(even) {
}
</style>
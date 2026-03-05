<template>
  <div class="add-task-container">
    <form class="task-form">
      <h2>Ajouter une nouvelle tâche</h2>
      <div class="form-group">
        <label for="title">Titre</label>
        <input type="text" id="title" placeholder="Entrez le titre" />
      </div>
      <div class="form-group">
        <label for="description">Description</label>
        <textarea id="description" rows="4" placeholder="Entrez la description"></textarea>
      </div>
      <button type="submit" class="btn-submit">Ajouter</button>
    </form>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
.add-task-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh; 
  background-color: #f5f5f5; 
}

.task-form {
  background-color: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
  width: 100%;
  max-width: 500px;
}

.task-form h2 {
  margin-top: 0;
  margin-bottom: 1.5rem;
  text-align: center;
}

.form-group {
  margin-bottom: 1rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: bold;
}

.form-group input,
.form-group textarea {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
  box-sizing: border-box;
}

.form-group textarea {
  resize: vertical;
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
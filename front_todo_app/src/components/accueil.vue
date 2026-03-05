<template>
  <div class="accueil-prive">
    <header class="header">
      <h1>My Tasks</h1>
      <div class="user-info">
        <span class="user-icon">
          <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" width="32" height="32">
            <circle cx="12" cy="8" r="4" stroke="#111" stroke-width="2" stroke-linecap="round"/>
            <path d="M4 20c0-4 3.582-7 8-7s8 3 8 7" stroke="#111" stroke-width="2" stroke-linecap="round"/>
          </svg>
        </span>
        <span class="user-name">Nom de la personne</span>
      </div>
    </header>
    <main>
      <div class="tasks-header">
        <h2>Mes tâches</h2>
        <button class="btn-add">+ Ajouter une tâche</button>
      </div>
      <div class="list-header">
        <span class="col-title">Titre + Description</span>
        <span class="col-status">Statut</span>
        <span class="col-date">Date de création</span>
        <span class="col-actions">Actions</span>
      </div>
      <ul class="task-list">
        <li class="task-item" v-for="(task, index) in tasks" :key="index">
          <div class="task-content">
            <div class="title-desc">
              <div class="title">{{ task.title }}</div>
              <div class="desc">{{ task.desc }}</div>
            </div>
            <span class="status">{{ task.status }}</span>
            <span class="date">{{ task.date }}</span>
            <div class="actions">
              <!-- Checkbox custom -->
              <label class="custom-checkbox" :title="'Activer/Terminer'">
                <input type="checkbox" v-model="task.done" />
                <span class="checkmark">
                  <svg v-if="task.done" viewBox="0 0 12 10" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M1 5L4.5 8.5L11 1" stroke="#111" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                  </svg>
                </span>
              </label>

              <!-- Stylo (modifier) -->
              <span class="icon edit" title="Modifier">
                <svg viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M14.85 2.15a1.5 1.5 0 0 1 2.12 2.12L6.5 14.75l-3 .75.75-3L14.85 2.15z" stroke="#111" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
              </span>

              <!-- Poubelle (supprimer) -->
              <span class="icon delete" title="Supprimer">
                <svg viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M3 5h14M8 5V3h4v2M6 5l1 11h6l1-11" stroke="#e53e3e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
              </span>
            </div>
          </div>
        </li>
      </ul>
    </main>
  </div>
</template>

<script setup lang="ts">
import { reactive } from 'vue'

const tasks = reactive([
  { title: 'Gestion des écoles', desc: 'Description de la tâche', status: 'activate', date: '2026-03-03', done: false },
  { title: 'Préparer réunion', desc: 'Préparer les slides pour la réunion', status: 'pending', date: '2026-03-04', done: false },
])
</script>

<style scoped>
.accueil-prive {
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

.user-info {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.user-icon {
  font-size: 2rem;
}

.user-name {
  font-size: 1.2rem;
  font-weight: 500;
}

.tasks-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.tasks-header h2 {
  margin: 0;
}

.btn-add {
  padding: 0.5rem 1rem;
  background-color: #080808;
  color: white;
  border: none;
  border-radius: 15px;
  cursor: pointer;
  font-size: 1rem;
}

.btn-add:hover {
  background-color: #333;
}

.list-header {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1fr;
  background-color: #f2f2f2;
  font-weight: bold;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-bottom: none;
  border-radius: 4px 4px 0 0;
}

.list-header span {
  display: block;
}

/* Colonne Actions centrée */
.list-header .col-actions {
  text-align: center;
}

.task-list {
  list-style: none;
  padding: 0;
  margin: 0;
  border: 1px solid #ddd;
  border-top: none;
  border-radius: 0 0 4px 4px;
}

.task-item {
  border-bottom: 1px solid #eee;
}

.task-item:last-child {
  border-bottom: none;
}

.task-content {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1fr;
  align-items: center;
  padding: 0.75rem;
  gap: 0.5rem;
}

.title-desc .title {
  font-weight: bold;
  margin-bottom: 0.25rem;
}

.title-desc .desc {
  color: #555;
  font-size: 0.9rem;
}

.status,
.date {
  display: block;
  line-height: 1.5;
}

/* Actions centrées */
.actions {
  display: flex;
  gap: 0.75rem;
  justify-content: center;
  align-items: center;
}

/* Icônes SVG */
.icon {
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: transform 0.15s;
}

.icon:hover {
  transform: scale(1.2);
}

.icon svg {
  width: 20px;
  height: 20px;
}

/* Checkbox custom */
.custom-checkbox {
  display: flex;
  align-items: center;
  cursor: pointer;
}

.custom-checkbox input[type="checkbox"] {
  display: none;
}

.custom-checkbox .checkmark {
  width: 20px;
  height: 20px;
  border: 2px solid #111;
  border-radius: 3px;
  background-color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background-color 0.15s;
  flex-shrink: 0;
}

.custom-checkbox input[type="checkbox"]:checked + .checkmark {
  background-color: #fff;
}

.custom-checkbox .checkmark svg {
  width: 12px;
  height: 10px;
}

.custom-checkbox:hover .checkmark {
  border-color: #000;
  box-shadow: 0 0 0 2px rgba(0,0,0,0.08);
}
</style>
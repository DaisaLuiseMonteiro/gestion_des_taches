import {createRouter, createWebHistory} from 'vue-router'

// import des composants 
import Login from '../components/login.vue'
import Register from '../components/register.vue'
import ResetPassword from '../components/reset_password.vue'
import Accueil from '../components/accueil.vue'
import Index from '../components/index.vue'
import CreateTask from '../components/create_task.vue'
import UpdateTask from '../components/update-task.vue'
import UpdateUser from '../components/update_user.vue'



const routes= [
    {path: '/', component: Index},
    {path: '/update_task', component: UpdateTask},
    {path: '/update_user', component: UpdateUser},
    {path: '/', component: Index},
    {path: '/accueil', component: Accueil},
    {path: '/register', component: Register},
    {path: '/login', component:Login},
    {path: '/reset_password', component: ResetPassword},
    {path: '/createtask', component: CreateTask},

]

const router= createRouter({
    history:createWebHistory(), 
    routes
})

export default router

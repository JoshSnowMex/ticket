<script setup lang="ts">
import { ref, onMounted } from "vue";
import api from "../services/api";
import type { Ticket } from "../types/Ticket";
import TicketForm from "../components/TicketForm.vue";

const tickets = ref<Ticket[]>([]);

const loading = ref(false);
const error = ref("");

const fetchTickets = async () => {
  try {
    loading.value = true;
    error.value = "";

    const response = await api.get("/tickets");
    tickets.value = response.data;
  } catch (err) {
    error.value = "Error al cargar tickets";
  } finally {
    loading.value = false;
  }
};

onMounted(fetchTickets);
</script>

<template>
  <div style="padding: 20px;">
    <h1>Tickets</h1>

    <p v-if="loading">Cargando tickets...</p>
    <p v-if="error" style="color:red;">{{ error }}</p>

    <!-- 👇 Aquí montamos el componente -->
    <TicketForm @ticketCreated="fetchTickets" />

    <div style="margin-top: 20px;">
      <p>Total tickets: {{ tickets.length }}</p>
      <div v-if="!loading && !error" style="margin-top: 20px;">
        <ul>
          <li v-for="ticket in tickets" :key="ticket.id">
            {{ ticket.title }} - {{ ticket.priority }}
          </li>
        </ul>
      </div>
    </div>
  </div>
</template>
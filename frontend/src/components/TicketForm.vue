<script setup lang="ts">
import { ref } from "vue";
import api from "../services/api";
import type { CreateTicket } from "../types/Ticket";

const emit = defineEmits(["ticketCreated"]);

const newTicket = ref<CreateTicket>({
  title: "",
  description: "",
  priority: "Media"
});

const errors = ref({
  title: "",
  description: ""
});

const validateForm = () => {
  let isValid = true;

  errors.value.title = "";
  errors.value.description = "";

  if (!newTicket.value.title.trim()) {
    errors.value.title = "El título es obligatorio";
    isValid = false;
  }

  if (!newTicket.value.description.trim()) {
    errors.value.description = "La descripción es obligatoria";
    isValid = false;
  }

  return isValid;
};

const createTicket = async () => {
  if (!validateForm()) return;

  await api.post("/tickets", newTicket.value);

  emit("ticketCreated");

  newTicket.value = {
    title: "",
    description: "",
    priority: "Media"
  };
};
</script>

<template>
  <div>
    <h2>Crear Ticket</h2>
    <br />
    <input v-model="newTicket.title" placeholder="Título" />
    <p v-if="errors.title" style="color:red;">{{ errors.title }}</p>
    <br />
    <textarea v-model="newTicket.description" placeholder="Descripción"></textarea>
    <p v-if="errors.description" style="color:red;">{{ errors.description }}</p>
    <br />
    <select v-model="newTicket.priority">
      <option>Alta</option>
      <option>Media</option>
      <option>Baja</option>
    </select>
    <br />
    <button @click="createTicket">Crear</button>
  </div>
</template>
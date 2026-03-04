export interface Ticket {
  id: number;
  title: string;
  description: string;
  priority: string;
}

export interface CreateTicket {
  title: string;
  description: string;
  priority: string;
}
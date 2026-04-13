import axios from 'axios';

const BASE = 'http://localhost:5000';

export const uploadFile = (formData) => axios.post(`${BASE}/upload`, formData);
export const getPreview = () => axios.get(`${BASE}/preview`);
export const predict = (features) => axios.post(`${BASE}/predict`, { features });
export const optimize = (predicted, context) => axios.post(`${BASE}/optimize`, { predicted_energy: predicted, context });
export const simulateStep = () => axios.get(`${BASE}/simulate_step`);

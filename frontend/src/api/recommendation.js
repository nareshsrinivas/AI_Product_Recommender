import axios from 'axios';

const api = axios.create({
    baseURL: '/api' // Proxy handles the rest
});

export const getProducts = async () => {
    const response = await api.get('/products');
    return response.data;
};

export const getRecommendations = async (preference) => {
    const response = await api.post('/recommendations', { preference });
    return response.data;
};

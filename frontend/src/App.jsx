import React, { useState, useEffect } from 'react';
import PreferenceInput from './components/PreferenceInput';
import ProductList from './components/ProductList';
import { getProducts, getRecommendations } from './api/recommendation';

function App() {
    const [products, setProducts] = useState([]);
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState(null);
    const [isFiltered, setIsFiltered] = useState(false);

    // Load all products initially
    useEffect(() => {
        loadAllProducts();
    }, []);

    const loadAllProducts = async () => {
        setIsLoading(true);
        setError(null);
        try {
            const data = await getProducts();
            setProducts(data);
            setIsFiltered(false);
        } catch (err) {
            setError('Failed to load products. Check if backend is running.');
            console.error(err);
        } finally {
            setIsLoading(false);
        }
    };

    const handleSearch = async (preference) => {
        setIsLoading(true);
        setError(null);
        try {
            const data = await getRecommendations(preference);
            setProducts(data);
            setIsFiltered(true);
        } catch (err) {
            setError('Failed to get recommendations.');
            console.error(err);
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="container">
            <header>
                <h1>AI Product Recommender</h1>
                <p className="subtitle">Spearmint Technologies Pvt.Ltd.</p>
            </header>

            <PreferenceInput onSearch={handleSearch} isLoading={isLoading} />

            {error && <div className="error">{error}</div>}

            {isFiltered && !isLoading && (
                <div style={{ textAlign: 'center', marginBottom: '2rem' }}>
                    <button
                        onClick={loadAllProducts}
                        style={{ background: 'transparent', color: 'var(--text-secondary)', border: '1px solid var(--border-color)' }}
                    >
                        Show All Products
                    </button>
                </div>
            )}

            {isLoading ? (
                <div className="loading">Loading...</div>
            ) : (
                <ProductList products={products} />
            )}
        </div>
    );
}

export default App;

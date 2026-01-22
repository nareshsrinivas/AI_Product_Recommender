import React from 'react';

const ProductCard = ({ product }) => {
    return (
        <div className="product-card">
            <span className="product-category">{product.category}</span>
            <h3 className="product-name">{product.name}</h3>
            <p className="product-description">{product.description}</p>
            <div className="product-footer">
                <span className="product-price">${product.price}</span>
            </div>
        </div>
    );
};

export default ProductCard;

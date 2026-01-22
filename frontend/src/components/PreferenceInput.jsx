import React, { useState } from 'react';

const PreferenceInput = ({ onSearch, isLoading }) => {
    const [preference, setPreference] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (preference.trim()) {
            onSearch(preference);
        }
    };

    return (
        <form className="input-section" onSubmit={handleSubmit}>
            <input
                type="text"
                value={preference}
                onChange={(e) => setPreference(e.target.value)}
                placeholder="Ex: I want a cheap phone with good battery..."
                disabled={isLoading}
            />
            <button type="submit" disabled={isLoading || !preference.trim()}>
                {isLoading ? 'Searching...' : 'Find Matches'}
            </button>
        </form>
    );
};

export default PreferenceInput;

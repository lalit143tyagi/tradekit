import React, { useState } from 'react';
import axios from 'axios';

const Dashboard: React.FC = () => {
    const [symbol, setSymbol] = useState<string>('2885'); // Default to a known symbol for testing, e.g., SBIN
    const [signal, setSignal] = useState<string>('');
    const [error, setError] = useState<string>('');

    const fetchSignal = async () => {
        try {
            setError('');
            setSignal('Loading...');
            const response = await axios.get(`http://localhost:8000/strategy/${symbol}`);
            setSignal(response.data.signal);
        } catch (err) {
            setError('Failed to fetch trading signal.');
            setSignal('');
            console.error(err);
        }
    };

    return (
        <div>
            <h1>Trading Dashboard</h1>
            <div>
                <input
                    type="text"
                    value={symbol}
                    onChange={(e) => setSymbol(e.target.value)}
                    placeholder="Enter Symbol Token"
                />
                <button onClick={fetchSignal}>Get Signal</button>
            </div>
            {signal && <div><strong>Signal:</strong> {signal}</div>}
            {error && <div style={{ color: 'red' }}>{error}</div>}
        </div>
    );
};

export default Dashboard;
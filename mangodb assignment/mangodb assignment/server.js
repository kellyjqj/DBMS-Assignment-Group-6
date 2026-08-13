const express = require('express');
const { MongoClient } = require('mongodb');
const mongoSanitize = require('express-mongo-sanitize');

const app = express();
app.use(express.json());

const url = 'mongodb://localhost:27017';
const client = new MongoClient(url);
let db;

async function startServer() {
    await client.connect();
    db = client.db('security_db');
    console.log(' Connected successfully to MongoDB');

    app.listen(3000, () => {
        console.log(' Server running on http://localhost:3000');
    });
}
startServer();

// 1. VULNERABLE ENDPOINT
app.post('/api/vulnerable/customer', async (req, res) => {
    const startTime = performance.now();
    try {
        const customer = await db.collection('customers').findOne({
            Email: req.body.email
        });

        const endTime = performance.now();
        const latency = (endTime - startTime).toFixed(2);

        if (customer) {
            res.status(200).json({ status: "Success", latency_ms: latency, data: customer });
        } else {
            res.status(404).json({ status: "Not Found", latency_ms: latency, message: "Customer not found" });
        }
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});


app.post('/api/secured/customer', async (req, res) => {
    const startTime = performance.now();
    try {
        const safeEmail = String(req.body.email || '');

        const customer = await db.collection('customers').findOne({
            Email: safeEmail
        });

        const endTime = performance.now();
        const latency = (endTime - startTime).toFixed(2);

        if (customer) {
            res.status(200).json({ status: "Success", latency_ms: latency, data: customer });
        } else {
            res.status(404).json({ status: "Blocked/Not Found", latency_ms: latency, message: "Customer not found" });
        }
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});



// HOW TO TEST THIS API:
// 1. Run: node server.js
// 2. Open Thunder Client (VS Code extension) or Postman
// 3. Send a POST request to: http://localhost:3000/api/vulnerable/customer
// 4. Request Body (JSON): { "email": "test@example.com" }


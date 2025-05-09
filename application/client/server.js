//File Name: server.js
//Creator: 
//Description: Entry point for the Express server that serves a SvelteKit app. The server listens on port 3000.

// Import SvelteKit's built handler and necessary frameworks 
import { handler } from './build/handler.js';
import express from 'express';

// Create an Express application instance
const app = express();

// Endpoint to verify server is running
app.get('/sanity', (_, res) => {
    var param = { value: "hello world"};
    res.header('Content-Type', 'application/json; charset=utf-8');
    res.send(param);
})

// Use the SvelteKit handler to serve frontend routes 
app.use(handler);

// Start the server and listen on port 3000
app.listen(3000, () => {
    console.log("Listening on port 3000");
});

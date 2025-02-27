import { handler } from './build/handler.js';
import express from 'express';

const app = express();

/**Sanity check to make sure our server is at least somewhat working */
app.get('/sanity', (_, res) => {
    var param = { value: "hello world"};
    res.header('Content-Type', 'application/json; charset=utf-8');
    res.send(param);
})

app.use(handler);

app.listen(3000, () => {
    console.log("Listening on port 3000");
});
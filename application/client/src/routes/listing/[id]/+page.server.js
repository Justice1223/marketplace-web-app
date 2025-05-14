import {local} from "$lib/origin.js"
import {error} from "@sveltejs/kit"

export async function load({url, params}) {
    const result = await fetch(`${local}/api/listing/${params.id}`);
    console.log(result);
    if (!result.ok) {
        console.log("Error fetching listing");
        error(404, {
            message: "Not found"
        });
    }
    return {
        listing: await result.json()
    };
}

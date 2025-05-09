import {local} from "$lib/origin.js"
import { buildQueryParams } from "$lib/requests.js";

export async function load({url}) {
    const q = url.searchParams.get('q');
    const c = url.searchParams.get('c');
    const p = url.searchParams.get('p');
    const sort = url.searchParams.get('sort');

    const queryPart = buildQueryParams([{n:'q', v: q}, {n:'c', v:c}, {n:'p', v:p}, {n:'sort', v:sort}]);
    console.log(queryPart);
    const result = await fetch(`${local}/api/search${queryPart}`);

    if (!result.ok) {
        console.log("fetch error: " + result.statusText);
        return {results: {}};
    }

    console.log("EEEEE");
    const resultsJson = await result.json();
    return {
        results: resultsJson.results, 
        count: resultsJson.count, 
        params: {
            q: q,
            c: c,
            p: p,
            sort: sort
        }
    };
}

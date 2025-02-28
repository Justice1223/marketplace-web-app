import { base } from "$app/paths";
import { memberDetails } from "$lib/members";


export const load = async () => {
    const pageData = memberDetails.entries();

    // I don't know why javascript's iterator helpers don't work for this map
    // but oh well, guess I'll do it myself...
    const teamMembers = [];

    for (const entry of pageData) {
        teamMembers.push({
            name: entry[0],
            ...entry[1]
        });
    }

    return {
        team: teamMembers,
    }

}
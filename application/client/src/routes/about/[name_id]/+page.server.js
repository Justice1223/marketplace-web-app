import {error} from "@sveltejs/kit"
import { memberDetails } from '$lib/members'

export const load = ({params}) => {
    if (!memberDetails.has(params.name_id)) {
        error(404, `Member ${params.name_id} does not exist`);
    }

    const memberInfo = memberDetails.get(params.name_id);

    return {
        name: params.name_id,
        ...memberInfo,
    };
}
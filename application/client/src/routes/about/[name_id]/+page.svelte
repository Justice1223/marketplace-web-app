<script>
    let { data } = $props();
</script>

<h1>{data.name}</h1>
<hr>
<img src="image/profile_{data.name}" alt="{data.name}'s Profile picture">
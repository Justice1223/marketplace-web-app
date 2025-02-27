<script>
    let team = [
      { name: "Ryan", role: "Team Leader" },
      { name: "Carter", role: "Front End" },
      { name: "Zari", role: "Back End" },
      { name: "Nipun", role: "Back End" },
      { name: "Aaron", role: "Github Master" }
    ];
</script>
  
<h1 class="centered">About Us</h1>
<p class="centered">We are a group of five student working together.</p>

<div class="team">
{#each team as member}
    <a href="about/{member.name}" class="card">
        <img src="image/profile_{member.name}.jpg" alt={member.name} />
        <h2>{member.name}</h2>
        <p>{member.role}</p>
    </a>
{/each}
</div>

<style>
h1 {
    text-align: center;
    margin-bottom: 1rem;
}

.centered {
    text-align: center;
}

.team {
    display: flex;
    gap: 1rem;
    flex-wrap: wrap;
    justify-content: center;
}

.card {
    text-decoration: none;
    color: darkgrey;
    background: #f3f4f6;
    padding: 1rem;
    border-radius: 8px;
    text-align: center;
    box-shadow: 0px 2px 5px rgba(0, 0, 0, 0.1);
}

.card img {
    border-radius: 50%;
    width: 80px;
    height: 80px;
    object-fit: cover;
}

.card h2 {
    margin: 0.5rem 0 0;
}

.card p {
    color: #555;
    font-size: 0.9rem;
}
</style>
  
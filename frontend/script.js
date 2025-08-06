const API_BASE = 'http://localhost:8000';
let currentItinerary = null;

async function generateItinerary() {
    const destination = document.getElementById('destination').value;
    const day = document.getElementById('day').value;
    
    if (!destination || !day) {
        alert('Please fill in all fields');
        return;
    }
    
    document.getElementById('loading').style.display = 'block';
    
    try {
        const response = await fetch(`${API_BASE}/generate-itinerary`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ destination, day })
        });
        
        const data = await response.json();
        currentItinerary = { destination, day, itinerary: data.itinerary };
        
        document.getElementById('itinerary-content').textContent = data.itinerary;
        document.getElementById('itinerary-result').style.display = 'block';
        
    } catch (error) {
        alert('Error generating itinerary: ' + error.message);
    } finally {
        document.getElementById('loading').style.display = 'none';
    }
}

async function saveItinerary() {
    if (!currentItinerary) return;
    
    try {
        await fetch(`${API_BASE}/save-itinerary`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(currentItinerary)
        });
        
        alert('Itinerary saved!');
        loadSavedItineraries();
        
    } catch (error) {
        alert('Error saving itinerary: ' + error.message);
    }
}

async function loadSavedItineraries() {
    try {
        const response = await fetch(`${API_BASE}/itineraries`);
        const itineraries = await response.json();
        
        const container = document.getElementById('saved-list');
        container.innerHTML = '';
        
        itineraries.forEach(item => {
            const div = document.createElement('div');
            div.className = 'saved-item';
            div.innerHTML = `
                <strong>${item.destination}</strong> - ${item.day}
                <p>${item.itinerary}</p>
            `;
            container.appendChild(div);
        });
        
    } catch (error) {
        console.error('Error loading saved itineraries:', error);
    }
}

// Load saved itineraries on page load
loadSavedItineraries();
document.addEventListener('DOMContentLoaded', () => {
    const dateInput = document.querySelector('#reservation_date');
    const slotSelect = document.querySelector('#reservation_slot');
    const bookingForm = document.querySelector('#booking-form');

    // 1. Set current date as default
    const today = new Date().toISOString().slice(0, 10);
    dateInput.value = today;

    // 2. Fetch booked slots and disable them
    async function updateSlots() {
        const date = dateInput.value;
        const response = await fetch(`/api/bookings/?date=${date}`);
        const bookings = await response.json();

        // Reset all options first
        slotSelect.querySelectorAll('option').forEach(option => option.disabled = false);

        // Disable booked slots
        bookings.forEach(booking => {
            const option = slotSelect.querySelector(`option[value="${booking.reservation_slot}"]`);
            if (option) option.disabled = true;
        });
    }

    // Initial slot update on page load
    updateSlots();

    // Update slots whenever the date changes
    dateInput.addEventListener('change', updateSlots);

    // 3. Submit form using fetch API
    bookingForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const data = {
            first_name: document.querySelector('#first_name').value,
            reservation_date: dateInput.value,
            reservation_slot: slotSelect.value
        };

        const response = await fetch('/api/bookings/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            alert('Booking successful!');
            updateSlots();  // refresh slots
        } else {
            const err = await response.json();
            alert('Error: ' + JSON.stringify(err));
        }
    });
});

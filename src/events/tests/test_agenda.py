from datetime import time, timedelta
 
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
 
from authentication.models import (
    Address,
    CustomUserContributer,
    CustomUserOrganizer,
)
from contribution.models import Contribution
from events.models import Event, Timeslot
 
 
class EventAgendaTests(TestCase):
    """Tests für die Zuordnung von Beiträgen zu Zeitslots."""
 
    def setUp(self):
        self.address = Address.objects.create(
            country="Deutschland",
            city="Dresden",
            street="Teststraße",
            houseNbr=1,
        )
        self.organizer = CustomUserOrganizer.objects.create_user(
            username="organizer",
            email="orga@example.com",
            password="test-pw-123",
            address=self.address,
            telephone="+4935112345678",
        )
        self.event = self._create_event("Konferenz")
        self.slot1 = self._create_slot(self.event, 9, 10)
        self.slot2 = self._create_slot(self.event, 10, 11)
        self.beitrag1 = self._create_contribution("anna")
        self.beitrag2 = self._create_contribution("ben")
 
        self.client.force_login(self.organizer)
        self.url = reverse("events:event_agenda", args=[self.event.pk])
 
    # Hilfsmethoden
 
    def _create_event(self, title):
        day = timezone.localdate() + timedelta(days=30)
        return Event.objects.create(
            event_owner=self.organizer,
            title=title,
            location="Dresden",
            start_date=day,
            end_date=day,
        )
 
    def _create_slot(self, event, start_hour, end_hour):
        return Timeslot.objects.create(
            event=event,
            start=time(start_hour),
            end=time(end_hour),
            duration=(end_hour - start_hour) * 60,
            category="Vortrag",
        )
 
    def _create_contribution(self, username):
        contributor = CustomUserContributer.objects.create_user(
            username=username,
            email=f"{username}@example.com",
            password="test-pw-123",
            address=self.address,
            telephone="+4935187654321",
        )
        return Contribution.objects.create(
            fk_event=self.event,
            fk_contributor=contributor,
            accepted=True,
            duration_requested=45,
            description=f"Vortrag von {username}",
            requirements="Beamer",
        )
 
    def _post(self, slot_fuer_beitrag1=None, slot_fuer_beitrag2=None):
        return self.client.post(
            self.url,
            {
                f"timeslot_{self.beitrag1.pk}": (
                    slot_fuer_beitrag1.pk if slot_fuer_beitrag1 else ""
                ),
                f"timeslot_{self.beitrag2.pk}": (
                    slot_fuer_beitrag2.pk if slot_fuer_beitrag2 else ""
                ),
            },
        )
 
    def _assign(self, contribution, slot):
        contribution.fk_assigned_timeslot = slot
        contribution.save(update_fields=["fk_assigned_timeslot"])
 
    def _assert_assignments(self, slot_fuer_beitrag1, slot_fuer_beitrag2):
        self.beitrag1.refresh_from_db()
        self.beitrag2.refresh_from_db()
        self.assertEqual(self.beitrag1.fk_assigned_timeslot, slot_fuer_beitrag1)
        self.assertEqual(self.beitrag2.fk_assigned_timeslot, slot_fuer_beitrag2)
 
    # Tests
 
    def test_single_assignment(self):
        response = self._post(self.slot1)
 
        self.assertRedirects(response, self.url)
        self._assert_assignments(self.slot1, None)
 
    def test_duplicate_assignment_is_rejected(self):
        response = self._post(self.slot1, self.slot1)
 
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "Jedem Zeitslot darf höchstens ein Beitrag zugeordnet werden.",
            response.context["form"].non_field_errors(),
        )
        self._assert_assignments(None, None)
 
    def test_foreign_timeslot_is_rejected(self):
        anderes_event = self._create_event("Anderes Event")
        fremder_slot = self._create_slot(anderes_event, 12, 13)
 
        response = self._post(fremder_slot, self.slot2)
 
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            f"timeslot_{self.beitrag1.pk}", response.context["form"].errors
        )
        # Auch die gültige Auswahl darf nicht gespeichert werden.
        self._assert_assignments(None, None)
 
    def test_remove_assignment(self):
        self._assign(self.beitrag1, self.slot1)
 
        response = self._post()
 
        self.assertRedirects(response, self.url)
        self._assert_assignments(None, None)
 
    def test_swap_timeslots(self):
        self._assign(self.beitrag1, self.slot1)
        self._assign(self.beitrag2, self.slot2)
 
        response = self._post(self.slot2, self.slot1)
 
        self.assertRedirects(response, self.url)
        self._assert_assignments(self.slot2, self.slot1)

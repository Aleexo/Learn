import { Component, computed, signal } from '@angular/core';
import { ids, links, structures, type StructureId } from './structures';

@Component({
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  protected readonly structures = structures;
  protected readonly ids = ids;
  protected readonly selected = signal<StructureId>('vector');
  protected readonly current = computed(() => structures[this.selected()]);
  protected readonly connections = computed(() => [
    {
      title: 'Builds on',
      items: links
        .filter((l) => l.to === this.selected())
        .map((l) => ({ id: l.from, idea: l.idea })),
    },
    {
      title: 'Leads to',
      items: links
        .filter((l) => l.from === this.selected())
        .map((l) => ({ id: l.to, idea: l.idea })),
    },
  ]);

  protected readonly paths = links.map(({ from, to }) => {
    const a = structures[from],
      b = structures[to];
    const y = a.row * 72 + 36,
      end = b.row * 72 + 36;
    const mid = (y + end) / 2;
    // The long branch passes to the left of the ring.
    const d =
      a.row === b.row
        ? `M${a.x} ${y} H${b.x}`
        : `M${a.x} ${y} C${a.x} ${y + 36} ${b.x} ${mid - 18} ${b.x} ${end}`;
    return { from, to, d };
  });

  protected follow(id: StructureId) {
    this.selected.set(id);
    document.getElementById(id)?.focus();
  }
}

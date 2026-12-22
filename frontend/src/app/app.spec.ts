import { TestBed } from '@angular/core/testing';
import { App } from './app';
import { ids, links } from './structures';

it('connects every structure without cycles', () => {
  const reachable = new Set(['set']);
  for (const id of ids) {
    expect(reachable.has(id)).toBe(true);
    for (const edge of links.filter((l) => l.from === id)) {
      expect(ids.indexOf(edge.to)).toBeGreaterThan(ids.indexOf(id));
      reachable.add(edge.to);
    }
  }
});

it('shows vector space connections and follows them in both directions', async () => {
  const fixture = TestBed.createComponent(App);
  await fixture.whenStable();
  const root: HTMLElement = fixture.nativeElement;
  const details = () => root.querySelector('h2')?.textContent;
  expect(details()).toBe('Vector space');
  expect(root.querySelectorAll('aside button')).toHaveLength(4);
  root.querySelector<HTMLButtonElement>('aside button')!.click();
  await fixture.whenStable();
  expect(details()).toBe('Module');
  root.querySelector<HTMLButtonElement>('aside button:last-child')!.click();
  await fixture.whenStable();
  expect(details()).toBe('Vector space');
  root.querySelector<HTMLButtonElement>('#set')!.click();
  await fixture.whenStable();
  expect(details()).toBe('Set');
  expect(root.querySelector('h3')?.textContent).toBe('Leads to');
});

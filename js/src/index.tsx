/**
 * plotly-visx Widget Entry Point
 * 
 * This module exports the anywidget render function that bridges
 * Python (Jupyter) and the React-based visx visualization.
 */

import { createRoot, Root } from 'react-dom/client';
import App from './App';
import type { FigureSpec } from './types';

interface AnyWidgetModel {
  get(key: string): unknown;
  on(event: string, callback: () => void): void;
  off(event: string, callback: () => void): void;
}

interface AnyWidgetContext {
  model: AnyWidgetModel;
  el: HTMLElement;
}

/**
 * Render the chart widget into the container element
 */
function renderWidget(el: HTMLElement, figureSpec: FigureSpec | null): Root {
  const root = createRoot(el);
  
  // Loading state
  if (!figureSpec) {
    root.render(
      <div style={{
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '40px 20px',
        color: '#64748B',
        fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
        fontSize: '14px',
      }}>
        <div style={{
          display: 'flex',
          alignItems: 'center',
          gap: '12px',
        }}>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <circle cx="12" cy="12" r="10" opacity="0.3" />
            <path d="M12 2a10 10 0 0 1 10 10" strokeLinecap="round">
              <animateTransform
                attributeName="transform"
                type="rotate"
                from="0 12 12"
                to="360 12 12"
                dur="1s"
                repeatCount="indefinite"
              />
            </path>
          </svg>
          Loading chart...
        </div>
      </div>
    );
    return root;
  }

  // Empty data state
  if (!figureSpec.data || figureSpec.data.length === 0) {
    root.render(
      <div style={{
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '40px 20px',
        color: '#F59E0B',
        fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
        fontSize: '14px',
        backgroundColor: '#FFFBEB',
        borderRadius: '8px',
        border: '1px solid #FDE68A',
      }}>
        <div style={{ textAlign: 'center' }}>
          <div style={{ marginBottom: '8px', fontSize: '24px' }}>📊</div>
          <div>No data to display</div>
          <div style={{ fontSize: '12px', color: '#92400E', marginTop: '4px' }}>
            Chart type: {figureSpec.chartType || 'unknown'}
          </div>
        </div>
      </div>
    );
    return root;
  }

  // Render the chart
  root.render(<App figureSpec={figureSpec} />);
  return root;
}

/**
 * Main render function exported for anywidget
 */
export function render({ model, el }: AnyWidgetContext) {
  // Style the container
  el.style.display = 'inline-block';
  
  // Get initial figure spec
  let figureSpec = model.get('figure_spec') as FigureSpec | null;
  
  // Render the widget
  let root = renderWidget(el, figureSpec);

  // Listen for changes to figure_spec (for reactive updates)
  const updateHandler = () => {
    figureSpec = model.get('figure_spec') as FigureSpec | null;
    root.unmount();
    root = renderWidget(el, figureSpec);
  };

  model.on('change:figure_spec', updateHandler);

  // Return cleanup function
  return () => {
    model.off('change:figure_spec', updateHandler);
    root.unmount();
  };
}

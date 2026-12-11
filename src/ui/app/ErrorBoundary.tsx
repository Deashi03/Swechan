/**
 * 1.3.2: a crash in a screen never leaves a white screen. The boundary shows what happened and offers to
 * go to the start page or reload; saved progress is not touched. It resets when the route changes.
 */
import { Component, type ReactNode } from 'react';

type Props = { children: ReactNode; resetKey: string };
type State = { error: Error | null; key: string };

export class ErrorBoundary extends Component<Props, State> {
  state: State = { error: null, key: this.props.resetKey };

  static getDerivedStateFromError(error: Error): Partial<State> {
    return { error };
  }

  static getDerivedStateFromProps(props: Props, state: State): Partial<State> | null {
    return props.resetKey !== state.key ? { error: null, key: props.resetKey } : null;
  }

  componentDidCatch(error: Error) {
    console.error('screen crashed', error);
  }

  render() {
    if (!this.state.error) return this.props.children;
    return (
      <div className="stack" role="alert" style={{ padding: 'var(--sp-5) 0' }}>
        <h1>Något gick fel</h1>
        <p className="muted">Skärmen kunde inte visas. Din sparade progression påverkas inte.</p>
        <p className="xsmall faint" style={{ wordBreak: 'break-word' }}>{this.state.error.message}</p>
        <button className="btn block" onClick={() => location.reload()}>Ladda om</button>
        <button className="btn secondary block" onClick={() => { location.hash = '#/'; this.setState({ error: null }); }}>Till startsidan</button>
      </div>
    );
  }
}

import { useRef, useState } from "react";
import { orderTotal } from "./orderTotal.js";
import { validateOrder } from "./validateOrder.js";

export const STEPS = ["datos", "pago", "resumen"];
export const EMPTY_FORM = {
  name: "",
  email: "",
  phone: "",
  address: "",
  method: "card",
};

const FIELDS_BY_STEP = {
  datos: ["name", "email", "phone", "address"],
  pago: ["payment"],
  resumen: [],
};

/**
 * Multi-step checkout hook preserving form state across steps and guarding
 * against synchronous double-submission with a ref lock.
 */
export function useCheckout({ lines, catalog, createOrder }) {
  const [step, setStep] = useState("datos");
  const [form, setForm] = useState(EMPTY_FORM);
  const [errors, setErrors] = useState({});
  const [submitting, setSubmitting] = useState(false);
  const [order, setOrder] = useState(null);
  const [error, setError] = useState(null);
  const inFlightRef = useRef(false);

  const buildOrderPayload = () => ({
    customer: {
      name: form.name,
      email: form.email,
      phone: form.phone,
      address: form.address,
    },
    lines: lines.map((line) => ({
      productId: line.productId,
      qty: line.qty,
      price: line.price,
    })),
    payment: { method: form.method },
  });

  const setField = (name, value) => {
    setForm((current) => ({ ...current, [name]: value }));
  };

  const next = () => {
    const idx = STEPS.indexOf(step);
    if (idx === -1 || step === "resumen") {
      return false;
    }
    const stepFields = FIELDS_BY_STEP[step] || [];
    const found = validateOrder(buildOrderPayload(), catalog).filter((entry) =>
      stepFields.includes(entry.field)
    );
    if (found.length > 0) {
      setErrors(Object.fromEntries(found.map((entry) => [entry.field, entry.code])));
      return false;
    }
    setErrors({});
    setStep(STEPS[idx + 1]);
    return true;
  };

  const back = () => {
    const idx = STEPS.indexOf(step);
    if (idx <= 0) {
      return;
    }
    setErrors({});
    setError(null);
    setStep(STEPS[idx - 1]);
  };

  const submit = async () => {
    if (step !== "resumen" || inFlightRef.current) {
      return null;
    }
    inFlightRef.current = true;
    setSubmitting(true);
    setError(null);

    try {
      const payload = buildOrderPayload();
      const provisionalTotal = orderTotal(lines, catalog).total;
      const created = await createOrder({ ...payload, total: provisionalTotal });
      setOrder(created);
      setStep("confirmado");
      return created;
    } catch (err) {
      setError(err);
      return null;
    } finally {
      inFlightRef.current = false;
      setSubmitting(false);
    }
  };

  const reset = () => {
    inFlightRef.current = false;
    setStep("datos");
    setForm(EMPTY_FORM);
    setErrors({});
    setSubmitting(false);
    setOrder(null);
    setError(null);
  };

  return {
    step,
    form,
    errors,
    submitting,
    order,
    error,
    setField,
    next,
    back,
    submit,
    reset,
  };
}
